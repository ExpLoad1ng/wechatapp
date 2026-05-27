package com.service;

import com.baomidou.mybatisplus.mapper.Wrapper;
import com.baomidou.mybatisplus.service.IService;
import com.utils.PageUtils;
import com.entity.DiscussyonghuyoujiEntity;
import java.util.List;
import java.util.Map;
import com.entity.vo.DiscussyonghuyoujiVO;
import org.apache.ibatis.annotations.Param;
import com.entity.view.DiscussyonghuyoujiView;


/**
 * 用户游记评论表
 *
 * @author 
 * @email 
 * @date 2030-02-11 16:46:56
 */
public interface DiscussyonghuyoujiService extends IService<DiscussyonghuyoujiEntity> {

    PageUtils queryPage(Map<String, Object> params);
    
   	List<DiscussyonghuyoujiVO> selectListVO(Wrapper<DiscussyonghuyoujiEntity> wrapper);
   	
   	DiscussyonghuyoujiVO selectVO(@Param("ew") Wrapper<DiscussyonghuyoujiEntity> wrapper);
   	
   	List<DiscussyonghuyoujiView> selectListView(Wrapper<DiscussyonghuyoujiEntity> wrapper);
   	
   	DiscussyonghuyoujiView selectView(@Param("ew") Wrapper<DiscussyonghuyoujiEntity> wrapper);
   	
   	PageUtils queryPage(Map<String, Object> params,Wrapper<DiscussyonghuyoujiEntity> wrapper);
   	

}

