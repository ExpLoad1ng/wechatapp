package com.dao;

import com.entity.LvyouyoujiEntity;
import com.baomidou.mybatisplus.mapper.BaseMapper;
import java.util.List;
import java.util.Map;
import com.baomidou.mybatisplus.mapper.Wrapper;
import com.baomidou.mybatisplus.plugins.pagination.Pagination;

import org.apache.ibatis.annotations.Param;
import com.entity.vo.LvyouyoujiVO;
import com.entity.view.LvyouyoujiView;


/**
 * 旅游游记
 * 
 * @author 
 * @email 
 * @date 2030-02-11 16:46:55
 */
public interface LvyouyoujiDao extends BaseMapper<LvyouyoujiEntity> {
	
	List<LvyouyoujiVO> selectListVO(@Param("ew") Wrapper<LvyouyoujiEntity> wrapper);
	
	LvyouyoujiVO selectVO(@Param("ew") Wrapper<LvyouyoujiEntity> wrapper);
	
	List<LvyouyoujiView> selectListView(@Param("ew") Wrapper<LvyouyoujiEntity> wrapper);

	List<LvyouyoujiView> selectListView(Pagination page,@Param("ew") Wrapper<LvyouyoujiEntity> wrapper);
	
	LvyouyoujiView selectView(@Param("ew") Wrapper<LvyouyoujiEntity> wrapper);
	

}
